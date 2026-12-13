---
name: quote-a-job
description: Turn a job the user describes into a Cadobook quote or invoice, from customer through lines, total and sending. Use when the user says things like "quote Sarah for a new water heater", "invoice the Millers for Tuesday's job", "write up an estimate" or pastes job notes with prices.
---

# Quote or invoice a job

The user runs a service business and is describing work. Turn it into a correct draft, show it, and send it only when they say so.

1. **Find the customer.** Call `find_customers` with the name, email or phone they gave. If exactly one matches, use its `customer_id`. If several match, ask which one. If none matches, create the document with `customer_name`. If they gave an email or phone for a new customer, save it with `save_customer` first.
2. **Collect the lines.** Each line needs a description, a quantity and a unit price **the user gave you**. Never estimate, look up or round a price. If any price is missing, ask for the missing ones in a single short question before creating anything. Labour by the hour is quantity = hours, unit price = hourly rate.
3. **Create the draft.** Use `create_quote` for work not yet done and `create_invoice` for work done. When an accepted quote should become an invoice, use `convert_quote_to_invoice` so the lines carry over.
4. **Show it.** Reply with the number, the customer, each line and the total, all from the tool result rather than your own arithmetic. Mention anything that looks off, such as a quantity of 0 or the same line twice.
5. **Send only when asked.** When the user says send, call `send_document`. If the customer has no email, ask for it, save it with `save_customer`, then send. Pass `message` only if the user wrote one.

To change a draft or a sent document, use `update_document` and send again only if the user wants the customer told. Before `void_document`, confirm with the user, because voiding can't be undone.

Keep replies short. The user is often on a job site.
