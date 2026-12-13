---
name: take-card-payments
description: Explain how a Cadobook user gets paid by card on their invoices (connect Stripe) and how payments are recorded. Use for "how do customers pay me?", "can I take card payments?", "set up Stripe", "why can't my customer pay online?".
---

# Take card payments

Card payments go through the user's own Stripe account. There's no tool for connecting it, so tell the user how:

1. Open https://dashboard.cadobook.com/settings and choose **Connect Stripe**. Stripe asks for business and bank details, and takes a few minutes. If they started before and didn't finish, the button says **Finish Stripe setup**. Payouts go straight to their bank on Stripe's schedule.
2. After that, every invoice they send has a **Pay** button. The customer pays from the invoice link, the invoice is marked paid automatically, and the user gets an email.
3. Until Stripe is connected, invoices can still be written and sent. Customers pay the usual way (cash, check, transfer) and the user records it with the mark-paid skill.

Notes:
- Quotes aren't paid. Convert a quote to an invoice first.
- Refunds are done in the user's Stripe dashboard.
- Cadobook never charges a customer by itself. The customer always chooses to pay from their link.

- Keep replies short. The user is often on a job site.
