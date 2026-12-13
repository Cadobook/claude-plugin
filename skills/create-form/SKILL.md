---
name: create-form
description: Make a Cadobook request form customers fill in (with photos) to ask for a quote, and get its link. Use for "make a quote request form", "I want customers to send photos". For customers picking an appointment time, use booking-link instead.
---

# Create a request form

1. Call `list_forms` first. If a similar form exists, offer its link instead of making a duplicate.
2. Unless the user already said, ask in one question what they need to know before quoting. Typical answers: what the job is, the address, photos, and when they'd like it done.
3. Call `create_form` with a short `title` ("Request a quote"), an optional one-sentence `intro`, and `fields`. Each field has a `label`, a `kind` and whether it's `required`. Kinds:
   - `text`: short answer;
   - `long_text`: description;
   - `address`: job site;
   - `date`: preferred date;
   - `photos`: pictures;
   - `choice`: pick one from `options`.
   Name, email and phone are always asked, so don't add them as fields.
4. Give the user the returned link and where to use it: their website, their Google Business profile, or a text to a customer.

- Keep replies short. The user is often on a job site.
