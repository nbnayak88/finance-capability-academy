# The E-Invoice the Tax Portal Rejected

**Finance Wednesday · Week 4 · 2027-01-27 · FI04 Origin Story · Digital Tax Enterprises**

![The E-Invoice the Tax Portal Rejected](week-04-FI04-origin-story.png)

## 1. The Story
- A country made e-invoices mandatory. OmniVerse Energy's local unit went live on time.
- Billing saw 'sent' on every invoice. The portal had rejected 37 for bad buyer tax IDs.
- Customers would not pay without a cleared e-invoice, and the VAT return did not match.

## 2. Who Is in the Room
- OmniVerse Energy: Farah, Head of Indirect Tax, owns e-invoicing compliance.
- Marco, billing lead, watched the send step, not the tax authority's reply.
- The customer master team, who loaded buyer tax IDs without a format check.

## 3. The Decision
- An e-invoice is complete only when the authority's accepted response is stored.
- Rejections land in a named team's worklist with a fix-by time, every working day.
- Buyer tax IDs are checked for format at master data entry, before the first invoice.

## 4. The Smallest Useful Architecture
Create invoice → Validate data → Submit to portal → Read response → Fix rejections → Store cleared

Track what the authority accepted, not only what the system sent.

## 5. Keep These Distinct
| Idea | Meaning |
|---|---|
| Sent | Left our system for the portal |
| Accepted | Authority cleared and returned it |
| Rejected | Authority refused it, with a reason |
| Legal invoice | The cleared version a buyer can use |

## 6. Who Owns What
| Owner | Responsibility |
|---|---|
| Indirect tax | Owns rules and country changes |
| Billing lead | Fixes rejections by deadline |
| Master data | Checks tax ID formats at entry |
| IT run team | Keeps the connection running |

## Works in Any System. SAP as the Example
| Capability | Any platform | SAP example |
|---|---|---|
| Status tracking | Each document shows authority status | eDocument Cockpit in SAP DRC |
| Pre-submit checks | Validate tax IDs and fields first | Tax number format checks on business partner |
| Rejection worklist | Rejected items routed to an owner | Rejected eDocuments filtered in the cockpit |

## 7. Three Tabletop Tests
| Test | What happens | Expected result |
|---|---|---|
| T01 | Synthetic invoice with a buyer tax ID in the wrong format | Blocked before submission, with a message to fix master data |
| T02 | Portal returns a rejection for a valid-looking invoice | Status shows rejected, reason stored, billing lead sees it that day |
| T03 | Paper: compare sent, accepted, rejected counts for a day | Accepted plus rejected plus pending equals sent, with no gaps |

## 8. Key Takeaways
| Idea | Why it matters |
|---|---|
| Sent isn't done | Only accepted counts |
| Fix data upstream | Bad tax IDs cause rejections |
| Own the rejects | Daily worklist, named owner |

**Remember:** An e-invoice is finished when the tax authority accepts it, not when your system sends it. Ask: Who in your team sees a tax portal rejection on the day it happens?

**Interview tip:** If asked, "How do you run e-invoicing?", say track the authority's status, check data before sending and give rejections a daily owner.

## LinkedIn post

```
Every e-invoice said sent. The tax portal had rejected 37 of them.

• Treat accepted by the authority as done, not sent
• Check buyer tax IDs when master data is created
• Give rejections a named owner and a daily worklist

SAP is my worked example here. The pattern works in any platform.

Does your e-invoicing status show what the tax authority accepted?

Stream hub link in the first comment. Fictional OmniVerse case, not tenant-tested.
```

Scope of the SAP example: SAP Document and Reporting Compliance with SAP S/4HANA billing

Fictional OmniVerse Energy case. Illustrative, not tenant-tested. SAP is one example; the pattern is vendor neutral.
