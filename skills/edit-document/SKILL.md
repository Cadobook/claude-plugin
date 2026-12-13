---
name: edit-document
description: Change a Cadobook quote or invoice that isn't paid yet: lines, prices, notes or which customer it's for. Use for "add 2 more hours to INV-0012", "change the price on the Lee quote", "fix the notes".
---

# Edit a quote or invoice

1. Find the document and call `get_document` to see its current lines.
2. Build the full new list of `lines`, because `update_document` replaces all of them: keep the unchanged lines and apply the user's changes. Use only prices the user gave.
3. Call `update_document` with `lines`, `notes` and/or `customer_id`. Only drafts and sent documents can change. Paid, accepted and void ones can't, so offer to create a new one instead.
4. Show the new total. If it was already sent, the customer's link now shows the new version. Ask whether to send it again so they get an email about the change.

Moving a document to a different customer gives it a new link. The old customer's link stops working.

- Never invent, estimate, look up or round a price. Use only prices the user gave. If any is missing, ask for all the missing ones in one short question before creating anything.
- Nothing goes to a customer until the user says to send it.
- Keep replies short. The user is often on a job site.
