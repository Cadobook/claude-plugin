---
name: show-documents
description: List the user's Cadobook quotes and invoices with filters. Use for "show my quotes", "what did I invoice last week?", "open quotes", "drafts I haven't sent", "show INV-0012".
---

# Show quotes and invoices

- For one document, call `get_document` with its number or id and show its lines, status, total and customer.
- For a list, call `list_documents` with whatever the user asked for: `kind` (`quote` or `invoice`), `status` (draft, sent, accepted, paid, void or unpaid), `customer_id`, `since` and `until` (YYYY-MM-DD; work out the dates from today for "last week" or "this month").

Show one line per document, newest first: number, customer, status, total and date. If the list is long, show the 20 most recent and say how many more there are.

- Keep replies short. The user is often on a job site.
