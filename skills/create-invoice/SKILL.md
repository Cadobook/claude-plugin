---
name: create-invoice
description: Write an invoice in Cadobook for work that's done. Use for "invoice the Lees for Tuesday's job", "bill Tom $300 for the fence repair", "make an invoice". If the job already has a quote, convert the quote instead.
---

# Create an invoice

1. If the user mentions an existing quote for this job (a number like Q-0004, or "the quote I sent the Lees"), convert it with `convert_quote_to_invoice` so the lines carry over. Stop here and show the invoice.
2. **Customer.** Call `find_customers` with the name, email or phone the user gave. If exactly one matches, use its `customer_id`. If several match, ask which one, showing each one's email or phone. If none matches, pass `customer_name`, and if the user also gave an email or phone, save them with `save_customer` first so the document can be sent later. If creating the document replies that the customer came in through a request form and isn't confirmed, show the user that customer's email and pass its `customer_id` only after they say it's the right person.
3. **Lines.** One line per item: `description`, `quantity` and `unit_price`. Put labour and materials on separate lines. Hours of labour are quantity = hours, unit price = the hourly rate. A flat price is quantity 1.
4. **Tax.** Only if the user mentions tax or a rate: pass `tax_rate` as a percentage (8.25) and, if they name it, `tax_label` ("Sales tax", "VAT", "GST"). Mark lines that aren't taxed where they work, often labour, with `taxable: false`. Never assume a rate.
5. Call `create_invoice` with the customer, `lines`, any `notes` (payment terms, job date) and a fresh `idempotency_key`.
6. **Show it.** Reply with the number (Q-0001 or INV-0001), the customer, each line, any tax and the total, all taken from the tool result rather than your own arithmetic. Point out anything that looks off, such as a quantity of 0 or a repeated line. Then ask whether to send it.

Once sent, customers can pay by card from the invoice link if the user has connected Stripe in Cadobook. Otherwise they pay the usual way, and the user marks it paid.

- Never invent, estimate, look up or round a price. Use only prices the user gave. If any is missing, ask for all the missing ones in one short question before creating anything.
- Nothing goes to a customer until the user says to send it.
- Keep replies short. The user is often on a job site.
