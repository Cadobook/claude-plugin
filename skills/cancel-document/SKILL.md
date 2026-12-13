---
name: cancel-document
description: Cancel (void) a Cadobook quote or invoice that isn't paid. Use for "cancel INV-0007", "void that quote", "the job fell through".
---

# Cancel a quote or invoice

1. Find the document and show its number, customer and total.
2. Ask the user to confirm: cancelling can't be undone, and the customer's link will say it was cancelled.
3. Only after a clear yes, call `void_document`.
4. A paid invoice can't be cancelled. If one was paid by card, the user refunds it in Stripe.

If they only need to change something, offer the edit-document skill instead.

- Keep replies short. The user is often on a job site.
