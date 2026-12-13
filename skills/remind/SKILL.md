---
name: remind
description: Send a payment reminder for an unpaid Cadobook invoice, or a nudge on a quote with no answer. Use for "remind the Lees", "chase INV-0009", "nudge Tom about the quote", "follow up on overdue invoices".
---

# Send a reminder

1. Find the document. For a customer, call `list_documents` with their `customer_id`, `kind` = `invoice` and `status` = `unpaid` (or `kind` = `quote` and `status` = `sent` for a quote). For "everyone overdue", list all unpaid invoices and show the list first.
2. Suggest a short, friendly message such as "Just a reminder that invoice INV-0009 for $450 is still open. You can pay from the link below." Use the user's own wording if they gave some.
3. After the user approves the message, call `send_document` with it. It emails the same link again.
4. For several reminders, show the full list (customer, number, total) and send only after the user confirms it. Send one `send_document` per document.

Keep reminders polite. Never threaten fees or consequences the user didn't state.

- Nothing goes to a customer until the user says to send it.
- Keep replies short. The user is often on a job site.
