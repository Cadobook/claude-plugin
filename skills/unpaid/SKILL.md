---
name: unpaid
description: Show who owes the user money in Cadobook: unpaid invoices, oldest first. Use for "who owes me?", "what's outstanding?", "any unpaid invoices?", "how much am I owed?".
---

# Unpaid invoices

1. Call `list_documents` with `kind` = `invoice` and `status` = `unpaid`. Add `customer_id` or dates if the user narrowed it.
2. One line per invoice, oldest first: customer, number, total and when it was sent. End with the total owed. If nothing is unpaid, say so in one line.
3. Offer two follow-ups: resend a reminder (send skill, one invoice at a time, and never a batch without the user confirming the list), or mark an invoice paid if they were paid another way.

Never suggest a customer will be charged automatically. Customers pay from their link.

- Keep replies short. The user is often on a job site.
