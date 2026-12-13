<p align="center"><a href="https://cadobook.com"><img src="assets/banner.png" alt="Cadobook" width="100%"></a></p>

# Cadobook for Claude

Cadobook keeps the customers, quotes, invoices, request forms and bookings of a service business: plumbers, cleaners, electricians, landscapers, photographers and anyone else who quotes jobs and sends invoices. With this plugin, you run it by talking to Claude.

- **Quote a job:** "Quote Sarah Lee for replacing a 40-gallon water heater, $1,450 parts and 3 hours at $95." Claude drafts the quote, shows you the total and sends it when you say so.
- **Invoice and get paid:** turn an accepted quote into an invoice, or invoice work straight away. Customers get a link to view the invoice and, once you've connected Stripe in Cadobook, pay it by card.
- **Chase what's owed:** "Who still owes me?" lists unpaid invoices and helps you send reminders or mark cash payments.
- **Request forms:** make a form customers fill in with photos to ask for a quote, then share its link on your website.
- **Bookings:** "Let customers book estimate visits, weekdays 9 to 5." Claude makes a booking page to share. Customers pick a free time, and you both get an email with a calendar invite. "What's on this week?" lists what's booked.

Claude never invents prices. It asks you for any price it doesn't have, and it only sends something when you ask.

## Install

Add the Cadobook plugin from the Claude directory, or connect Cadobook directly as a connector. In Claude Code:

```
/plugin install cadobook --marketplace Cadobook/claude-plugin
```
The first time Claude uses it, you'll sign in to Cadobook with your email and approve access.

## What's inside

- `.mcp.json`: the Cadobook connector (`https://dashboard.cadobook.com/mcp`, OAuth sign-in, no API keys).
- `skills/`: one command per task, which you can also just ask for in plain words:
  - Quotes and invoices: `/cadobook:create-quote`, `/cadobook:create-invoice`, `/cadobook:quote-to-invoice`, `/cadobook:send-quote`, `/cadobook:send-invoice`, `/cadobook:repeat-invoice`, `/cadobook:edit-document`, `/cadobook:cancel-document`, `/cadobook:show-documents`
  - Getting paid: `/cadobook:unpaid`, `/cadobook:remind`, `/cadobook:mark-paid`, `/cadobook:request-deposit`, `/cadobook:take-card-payments`, `/cadobook:summary`
  - Customers: `/cadobook:find-customer`, `/cadobook:add-customer`, `/cadobook:customer-history`
  - Request forms: `/cadobook:create-form`, `/cadobook:show-forms`, `/cadobook:show-submissions`, `/cadobook:quote-from-request`
  - Bookings: `/cadobook:booking-link`, `/cadobook:show-bookings`, `/cadobook:cancel-booking`

## Support

Email support@cadobook.com or visit https://cadobook.com/help. Privacy policy: https://cadobook.com/privacy.
