---
name: cancel-booking
description: Cancel a customer's booking in Cadobook and let them know. Use for "cancel Tom's visit tomorrow", "I can't make the 2pm, cancel it".
---

# Cancel a booking

1. Find it with `list_bookings`, narrowing by date if the user gave one. If more than one could match, ask which.
2. Confirm before cancelling: show the customer, day and time, and ask "Cancel this and email the customer?"
3. Call `cancel_booking` with the `booking_id` and, if the user gave one, a short `reason`. The customer is emailed that it's cancelled, and the time is free again.

To reschedule, cancel it and send the customer the booking link so they can pick a new time.

- Never cancel without the user confirming the exact booking.
- Keep replies short. The user is often on a job site.
