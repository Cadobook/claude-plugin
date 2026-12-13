---
name: send
description: Email a Cadobook quote or invoice to the customer. Use for "send it", "send INV-0012 to Sarah", "email the quote", "resend the invoice".
---

# Send a quote or invoice

1. Work out which document. If it isn't clear from the conversation, ask, or find it with `list_documents`.
2. If the user hasn't seen the total yet, show it with `get_document` and ask for a go-ahead first.
3. Call `send_document`. Pass `message` only with words the user wrote or approved.
4. If it fails because the customer has no email, ask for it, save it with `save_customer` (using the customer's `customer_id`), then send again.
5. Confirm in one line: what was sent, to whom, and for how much.

Sending again resends the same link. Quotes let the customer view and accept. Invoices let them view and, with Stripe connected, pay by card.

- Nothing goes to a customer until the user says to send it.
- Keep replies short. The user is often on a job site.
