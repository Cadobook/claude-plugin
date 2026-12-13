---
name: booking-link
description: Make or change a Cadobook booking link, a page customers use to book an appointment in the user's opening hours. Use for "let customers book estimate visits", "booking page for my website", "change my hours", "turn off bookings over the holidays".
---

# Booking links

1. Call `list_booking_links` first. To change one, use `update_booking_link` with only the fields that change. To pause bookings, set `active` to false. Existing bookings are kept.
2. For a new one, you need:
   - what's being booked (`title`, e.g. "Free estimate visit");
   - its length in minutes;
   - the opening hours;
   - the timezone.
   Ask in one question for whichever the user hasn't given. Never guess hours or the timezone. A city is enough to work out the IANA name (Austin → America/Chicago).
3. Opening hours are a list of `{day, start, end}` in 24-hour time. To leave out a lunch break, give that day twice, e.g. 08:00–12:00 and 13:00–17:00.
4. Optional: `buffer_minutes` kept free after each booking for travel, `min_notice_hours` (default 2) and `max_days_ahead` (default 60).
5. Call `create_booking_link` and give the user the returned link to share on their website, Google profile or in messages.

A business can have several links, e.g. a 60-minute visit and a 15-minute call. Bookings across all of them never overlap. Customers get a confirmation email with a cancel link. The user gets an email for each booking.

- Keep replies short. The user is often on a job site.
