---
name: send-invoice
description: Email a Cadobook invoice to the customer so they can view and pay it. Use for "send the invoice", "send INV-0012 to Tom", "bill them", "email the invoice".
---

# Send an invoice

1. Work out which invoice. If it isn't clear from the conversation, call `list_documents` with `kind` = `invoice` (and the customer's `customer_id`), and confirm the invoice if there's more than one.
2. If the user hasn't seen the total, show it with `get_document` and get a go-ahead.
3. Call `send_document`. Pass `message` only with words the user wrote or approved, for example payment terms or thanks.
4. If it fails because the customer has no email, ask for it, save it with `save_customer` (with the customer's `customer_id`), then send again.
5. Confirm in one line: invoice number, customer, email address and total.

If the user has connected Stripe, the customer can pay by card from the link and it's marked paid automatically. If not, mention once that the take-card-payments skill explains how to set that up, and that cash, check or transfer payments are recorded with mark-paid.

- Nothing goes to a customer until the user says to send it.
- Keep replies short. The user is often on a job site.
