# The Invoice Approved Once and Paid Twice

**Finance Wednesday · Week 2 · 2027-01-13 · FI02 Origin Story · Autonomous Payables**

![The Invoice Approved Once and Paid Twice](week-02-FI02-origin-story.png)

## 1. The Story
- A turbine service supplier sent one invoice through Ariba and the same PDF by email.
- The Ariba copy was approved. The email copy was keyed as INV4471, not INV-4471.
- Both left in Friday's payment run. The duplicate check never fired.

## 2. Who Is in the Room
- OmniVerse Energy: Priya, Head of Accounts Payable, owns invoice-to-pay controls.
- Ravi, shared service clerk, keyed the emailed PDF as a non-PO invoice under a low limit.
- Lena, treasury analyst, released the bank file. The CFO asked why no check stopped it.

## 3. The Decision
- One intake channel per supplier: emailed copies from Ariba suppliers are routed, not keyed.
- The duplicate check compares normalised reference, supplier, amount and date.
- Suspected duplicates are blocked for payment and cleared by a named person before the run.

## 4. The Smallest Useful Architecture
Receive invoice → Normalise ref → Check duplicates → Block suspect → Clear or reject → Release payment

Check before the bank file: a miss costs a block, not cash.

## 5. Keep These Distinct
| Idea | Meaning |
|---|---|
| Approved invoice | Someone agreed the bill is valid |
| Posted invoice | A liability recorded in the ledger |
| Paid invoice | Cash has left in a payment run |
| Duplicate | Same supplier, ref, amount, date |

## 6. Who Owns What
| Owner | Responsibility |
|---|---|
| Head of AP | Owns duplicate rules, blocks |
| AP clerk | Keys only via approved channel |
| Treasury | Releases bank file after check |
| Supplier admin | Sets each supplier's channel |

## Works in Any System. SAP as the Example
| Capability | Any platform | SAP example |
|---|---|---|
| Single intake | One invoice channel per supplier | Ariba Invoicing for network suppliers |
| Duplicate check | Match normalised ref, amount, date | Duplicate invoice check in S/4HANA AP |
| Payment block | Suspect items held from the run | Payment block via Manage Supplier Line Items |

## 7. Three Tabletop Tests
| Test | What happens | Expected result |
|---|---|---|
| T01 | Synthetic: same invoice keyed as INV4471 and INV-4471 | Second is flagged as a likely duplicate and blocked for payment |
| T02 | Same reference and amount under two supplier records | Flag raised; supplier admin asked to merge or confirm the records |
| T03 | Paper: blocked item still in the proposal on run day | Item left out of the bank file until a named person clears it |

## 8. Key Takeaways
| Idea | Why it matters |
|---|---|
| Exact match fails | Normalise references first |
| One channel each | Two inboxes make two bills |
| Block, then pay | A held item costs no cash |

**Remember:** Approval says the bill is valid. A duplicate check before the run stops paying it twice. Ask: Which check stands between an approved invoice and the bank file?

**Interview tip:** If asked, "How do you stop duplicate payments?", say one intake channel per supplier, a normalised duplicate check and a payment block before the run.

## LinkedIn post

```
One invoice was approved once and paid twice. Every control said yes.

• Route each supplier through one invoice channel
• Normalise references before checking for duplicates
• Block suspects for payment until a named person clears them

SAP is my worked example here. The pattern works in any platform.

Where in your invoice-to-pay flow would a reformatted duplicate get caught?

Stream hub link in the first comment. Fictional OmniVerse case, not tenant-tested.
```

Scope of the SAP example: SAP S/4HANA Accounts Payable and SAP Ariba Invoicing

Fictional OmniVerse Energy case. Illustrative, not tenant-tested. SAP is one example; the pattern is vendor neutral.
