---
name: send-quote
description: Email a Cadobook quote to the customer so they can view and accept it. Use for "send the quote", "send Q-0004 to Sarah", "email the estimate", "resend the quote".
---

# Send a quote

1. Work out which quote. If it isn't clear from the conversation, call `list_documents` with `kind` = `quote` (and the customer's `customer_id`), and confirm the quote if there's more than one.
2. If the user hasn't seen the total, show it with `get_document` and get a go-ahead.
3. Call `send_document`. Pass `message` only with words the user wrote or approved, for example how long the price is good for.
4. If it fails because the customer has no email, ask for it, save it with `save_customer` (with the customer's `customer_id`), then send again.
5. Confirm in one line: quote number, customer, email address and total.

The customer gets a link to view the quote and accept it, and the user is emailed when they do. Once the work is done, use the quote-to-invoice skill.

- Nothing goes to a customer until the user says to send it.
- Keep replies short. The user is often on a job site.
