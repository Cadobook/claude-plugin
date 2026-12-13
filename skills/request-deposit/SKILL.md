---
name: request-deposit
description: Ask a customer for a deposit on a Cadobook quote, as a percentage or a fixed amount. Use for "take 30% up front on the Lee quote", "ask Tom for a $500 deposit", "deposit before I order materials".
---

# Request a deposit

1. Find the quote: a number like Q-0004, or `list_documents` with kind quote and the customer's name. If several could match, ask which one.
2. Use only the percentage or amount the user gave. If they didn't say how much, ask.
3. Call `request_deposit` with the `quote`, either `percent` or `amount` (never both) and a fresh `idempotency_key`. It makes a separate deposit invoice.
4. Show the deposit invoice's number and total, and ask whether to send it. When the user says yes, call `send_document` with it.

When the quote is later turned into an invoice, deposits are taken off automatically and the invoice shows the balance due. A voided deposit goes back onto the balance.

- Nothing goes to a customer until the user says to send it.
- Keep replies short. The user is often on a job site.
