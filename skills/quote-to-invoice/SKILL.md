---
name: quote-to-invoice
description: Turn an accepted Cadobook quote into an invoice with the same lines. Use for "they accepted, invoice it", "convert Q-0004", "job's done, bill them from the quote".
---

# Quote to invoice

1. Find the quote. Use its number if the user gave one. Otherwise call `list_documents` with `kind` = `quote` and the customer's `customer_id` (from `find_customers`), and confirm which quote if there's more than one.
2. Call `convert_quote_to_invoice`. It marks the quote accepted and returns a draft invoice. Calling it twice returns the same invoice, never a second one.
3. If the final job differed from the quote (extra hours, parts), apply the changes with `update_document` using prices the user gives.
4. Show the invoice number, lines and total from the result, and ask whether to send it.

- Never invent, estimate, look up or round a price. Use only prices the user gave. If any is missing, ask for all the missing ones in one short question before creating anything.
- Nothing goes to a customer until the user says to send it.
- Keep replies short. The user is often on a job site.
