---
name: mark-paid
description: Record that a Cadobook invoice was paid by cash, check or bank transfer. Use for "the Garcias paid cash", "mark INV-0009 paid", "Tom paid by check".
---

# Mark an invoice paid

1. Find the invoice. If the user named only a customer, call `list_documents` with `kind` = `invoice`, `status` = `unpaid` and their `customer_id`, and confirm which invoice if there's more than one.
2. Call `mark_invoice_paid`.
3. Confirm in one line: number, customer and amount.

Card payments through the invoice link are recorded automatically, so don't mark those. Quotes can't be paid; convert them to an invoice first.

- Keep replies short. The user is often on a job site.
