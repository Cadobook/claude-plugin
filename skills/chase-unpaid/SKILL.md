---
name: chase-unpaid
description: Show who owes the user money in Cadobook and help them follow up. Use for "who still owes me?", "what's outstanding?", "any unpaid invoices?", "remind the Lees about their invoice" or "the Garcias paid cash".
---

# Chase unpaid invoices

1. Call `list_documents` with `kind` = `invoice` and `status` = `unpaid`. Add a customer or date filter if the user named one.
2. Reply with one line per invoice: customer, number, total and how long ago it was sent. Put the oldest first and end with the total owed. If nothing is unpaid, say so in one line.
3. **Reminders.** When the user wants to nudge someone, call `send_document` for that invoice. It emails the same link again, and if they've connected Stripe the customer can pay by card from it. Add a short, polite `message` only when the user asks for one or approves your wording. Send one invoice per request, and don't send a batch without the user confirming the list.
4. **Paid another way.** When the user says a customer paid by cash, check or bank transfer, call `mark_invoice_paid`. Card payments through the link are recorded automatically, so don't mark those.

Never imply a customer was charged automatically. Customers always pay from the link themselves.
