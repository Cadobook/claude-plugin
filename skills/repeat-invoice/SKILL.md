---
name: repeat-invoice
description: Bill a customer again with the same lines as a previous Cadobook invoice, for regular work like monthly cleaning or lawn care. Use for "invoice the Lees again", "same as last month for Tom", "repeat INV-0010".
---

# Repeat an invoice

1. Find the previous invoice: the number the user gave, or the newest from `list_documents` with `kind` = `invoice` and the customer's `customer_id`.
2. Call `get_document` and show its lines and total. Ask: "Same again, or anything different this time?"
3. Call `create_invoice` with the same `customer_id`, the lines (with any changes the user gave, at the prices they gave), any `notes` (such as the new service period) and a fresh `idempotency_key`.
4. Show the new invoice number and total, and ask whether to send it.

- Never invent, estimate, look up or round a price. Use only prices the user gave. If any is missing, ask for all the missing ones in one short question before creating anything.
- Nothing goes to a customer until the user says to send it.
- Keep replies short. The user is often on a job site.
