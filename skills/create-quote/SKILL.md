---
name: create-quote
description: Write a quote (estimate) in Cadobook for a job the user describes. Use for "quote Sarah for a new water heater", "write up an estimate for the Millers", "price this job" or job notes with prices that haven't been done yet.
---

# Create a quote

1. **Customer.** Call `find_customers` with the name, email or phone the user gave. If exactly one matches, use its `customer_id`. If several match, ask which one, showing each one's email or phone. If none matches, pass `customer_name`, and if the user also gave an email or phone, save them with `save_customer` first so the document can be sent later. If creating the document replies that the customer came in through a request form and isn't confirmed, show the user that customer's email and pass its `customer_id` only after they say it's the right person.
2. **Lines.** One line per item: `description`, `quantity` and `unit_price`. Put labour and materials on separate lines. Hours of labour are quantity = hours, unit price = the hourly rate. A flat price is quantity 1.
3. **Tax.** Only if the user mentions tax or a rate: pass `tax_rate` as a percentage (8.25) and, if they name it, `tax_label` ("Sales tax", "VAT", "GST"). Mark lines that aren't taxed where they work, often labour, with `taxable: false`. Never assume a rate.
4. Call `create_quote` with the customer, `lines` and any `notes` the user wants on it (scope of work, how long the price is good for). Pass a fresh `idempotency_key` so a retry never makes a duplicate.
5. **Show it.** Reply with the number (Q-0001 or INV-0001), the customer, each line, any tax and the total, all taken from the tool result rather than your own arithmetic. Point out anything that looks off, such as a quantity of 0 or a repeated line. Then ask whether to send it.

If the customer accepts later, use the quote-to-invoice skill rather than retyping the lines.

- Never invent, estimate, look up or round a price. Use only prices the user gave. If any is missing, ask for all the missing ones in one short question before creating anything.
- Nothing goes to a customer until the user says to send it.
- Keep replies short. The user is often on a job site.
