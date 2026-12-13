---
name: add-customer
description: Add a customer to Cadobook or update one (email, phone, address, notes). Use for "add a customer", "save Jane's email", "update Tom's address", "note that the Lees have a dog".
---

# Add or update a customer

1. Call `find_customers` first so you don't make a duplicate.
2. To update a customer, call `save_customer` with their `customer_id`, their `name` and only the fields that change. Fields you leave out are kept.
3. To add a customer, call `save_customer` without `customer_id`. Fill in only details the user actually gave. If someone with the same name exists, ask whether it's the same person. Set `allow_duplicate` only when the user confirms it's a different person.
4. Confirm in one line what was saved.

`notes` is for things worth remembering on site: gate codes, pets, parking.

- Keep replies short. The user is often on a job site.
