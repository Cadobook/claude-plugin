---
name: summary
description: Summarise the user's Cadobook business for a period: invoiced, paid, owed and quotes outstanding. Use for "how did I do this month?", "what did I make last week?", "monthly summary".
---

# Business summary

1. Work out the period from what the user said, defaulting to this month, as `since` and `until` dates (YYYY-MM-DD).
2. Call `list_documents` once for invoices and once for quotes in that period.
3. Report in a few lines, all from the tool results:
   - invoiced: count and total;
   - paid: count and total;
   - still owed: unpaid invoices from the period;
   - quotes: how many were sent, accepted or are still open.
4. If quotes are waiting for an answer, list the oldest few and offer to resend them.

Totals in different currencies are reported separately, never added together.

- Keep replies short. The user is often on a job site.
