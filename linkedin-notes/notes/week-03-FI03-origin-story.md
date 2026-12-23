# Revenue Booked, but the Cash Never Came

**Finance Wednesday · Week 3 · 2027-01-20 · FI03 Origin Story · Intelligent Revenue Operations**

![Revenue Booked, but the Cash Never Came](week-03-FI03-origin-story.png)

## 1. The Story
- Q4 at OmniVerse Energy: sales booked strong revenue on gas deliveries to one big buyer.
- Credit checks passed on an old limit. Two shipments were disputed by email, never logged.
- Ninety days on, the invoices were open, the dispute unknown and the customer struggling.

## 2. Who Is in the Room
- OmniVerse Energy: Daniel, Credit and Collections Manager, owns receivables risk.
- Sofia, regional sales head, measured on booked revenue, not on cash received.
- Kenji, collections specialist, kept chasing the full amount, unaware of the dispute.

## 3. The Decision
- Report booked sales and cash received as separate numbers, with separate owners.
- Every credit limit gets a review date. An expired review blocks new orders.
- Every dispute is logged as a case linked to the invoice, so collections can see it.

## 4. The Smallest Useful Architecture
Score customer → Set credit limit → Check each order → Invoice and book → Log disputes → Collect cash

A sale is booked at invoice. It is only finished when cash arrives.

## 5. Keep These Distinct
| Idea | Meaning |
|---|---|
| Booked revenue | Recognised in the ledger at invoice |
| Cash received | Payment cleared against the invoice |
| Credit exposure | Open items plus orders not billed |
| Dispute case | Logged reason a customer won't pay |

## 6. Who Owns What
| Owner | Responsibility |
|---|---|
| Credit manager | Sets limits and review dates |
| Sales head | Owns orders and customer facts |
| Collector | Chases only undisputed amounts |
| Dispute owner | Resolves or rejects each case |

## Works in Any System. SAP as the Example
| Capability | Any platform | SAP example |
|---|---|---|
| Credit check | Order blocked over limit or stale review | SAP Credit Management check on sales orders |
| Dispute cases | Disputes linked to the invoice | SAP S/4HANA Dispute Management cases |
| Collections | Worklist by risk, minus disputes | SAP S/4HANA Collections Management worklist |

## 7. Three Tabletop Tests
| Test | What happens | Expected result |
|---|---|---|
| T01 | Synthetic order from a customer whose review date expired | Order is blocked for credit until the credit manager renews the limit |
| T02 | Customer disputes one shipment of three on an invoice | Case opened for that amount; collector chases only the rest |
| T03 | Paper: monthly report shows revenue up and cash flat | Gap shows as two lines with two owners, not one sales total |

## 8. Key Takeaways
| Idea | Why it matters |
|---|---|
| Booked isn't paid | Report sales and cash apart |
| Limits go stale | Give each a review date |
| Log every dispute | Collectors need to see them |

**Remember:** A sale is a promise to pay. Credit and collections turn it into cash, so measure both. Ask: Which number does your sales team see first: booked or collected?

**Interview tip:** If asked, "How do you link sales and cash?", say separate booked from collected, keep credit limits current and log every dispute as a case.

## LinkedIn post

```
Sales hit target in Q4. Ninety days later, the cash still had not come.

• Report booked revenue and cash received as two numbers
• Give every credit limit a review date that blocks orders
• Log each dispute as a case so collectors chase the right amount

SAP is my worked example here. The pattern works in any platform.

Does your collections team see customer disputes before they make the call?

Stream hub link in the first comment. Fictional OmniVerse case, not tenant-tested.
```

Scope of the SAP example: SAP S/4HANA Credit Management, Collections and Dispute Management

Fictional OmniVerse Energy case. Illustrative, not tenant-tested. SAP is one example; the pattern is vendor neutral.
