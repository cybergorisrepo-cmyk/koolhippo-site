# NEMUKABA: Paddle direct-sales draft (NOT PUBLIC)

Status: **draft only.** This file lives in `docs/`, which Netlify never serves (see `netlify.toml`),
so nothing here is public even after merge. Do not copy it into the live pages until the owner says
so, after the AWS Marketplace listing is done.

Why Paddle: Paddle is the Merchant of Record. It collects and files sales tax / VAT / GST worldwide,
handles fraud, chargebacks and buyer billing support, and pays KoolHippo LLC. Fee: 5% + US$0.50 per
transaction, no monthly fee (paddle.com/pricing, checked 2026-12-15).

Paddle's domain review checks koolhippo.com for: product description, pricing, features, Terms,
Refund Policy and Privacy Policy reachable from site navigation, company name in the Terms, HTTPS.
Refund window must be 14 to 90 days (30 recommended); "no refunds" is rejected.

---

## 1. New page: `/nemukaba/refunds` (Nemukaba Refund Policy)

**Last updated:** (launch date)
**Seller:** KoolHippo LLC, an Alabama limited liability company, USA.

This policy covers NEMUKABA subscriptions bought directly on koolhippo.com. Orders there are processed
by our online reseller Paddle.com, which is the Merchant of Record for those orders.

- **30-day money-back guarantee.** If NEMUKABA isn't right for you, ask for a full refund within
  30 days of your first payment for a plan. No reason needed.
- **Renewals.** You can ask for a refund of a renewal payment within 30 days of that renewal if you
  have not used the paid features since it renewed.
- **How to ask.** Go to [paddle.net](https://paddle.net), find your order with the email you used,
  and request a refund. You can also email support@koolhippo.com and we will help.
- **Cancel any time.** Cancelling stops the next renewal. Your install goes back to the Free plan and
  keeps your data.
- Refunds go back to the original payment method, usually within 5 to 10 business days.
- **AWS Marketplace purchases** are refunded under AWS Marketplace's process, not this page.
- Nothing here limits rights you have under the law.

## 2. Change to `/nemukaba/terms`, section 5 (Fees, renewals and refunds)

Add after the existing paragraph:

> **Buying on koolhippo.com.** Our order process is conducted by our online reseller Paddle.com.
> Paddle.com is the Merchant of Record for all our orders. Paddle provides all customer service
> inquiries and handles returns for those orders, and Paddle's Buyer Terms apply to the purchase.
> Plans are billed monthly or yearly in advance and renew automatically until cancelled. Taxes are
> calculated and collected by Paddle. Refunds follow the
> [Nemukaba Refund Policy](/nemukaba/refunds).

Also add a "Refund Policy" link to the "See also" line on the Nemukaba pages and to the footer's
Legal column.

## 3. Change to `/nemukaba/privacy`

Add a section "Payments":

> If you buy NEMUKABA on koolhippo.com, the purchase is handled by Paddle.com Market Ltd ("Paddle"),
> our reseller and Merchant of Record. Paddle collects your name, email, billing address, payment
> details and tax information to process the order, and acts as an independent controller of that
> data under its own privacy notice (paddle.com/legal/privacy). Paddle shares with us your name,
> email, company, country and order details so we can provide your license and support. We keep
> order records for 7 years for tax and accounting. We never see your full card number.

## 4. Change to `/nemukaba` product page (at launch only)

- Replace "not on sale yet" with live prices and a "Buy" / "Start subscription" button that opens
  Paddle Checkout. Planned: Free, Team US$149/month, Business US$499/month (owner to confirm).
- Paddle.js needs CSP changes in `netlify.toml` for the page that hosts checkout:
  `script-src https://cdn.paddle.com; frame-src https://buy.paddle.com https://sandbox-buy.paddle.com;
  connect-src https://*.paddle.com` (check Paddle docs at launch for the exact list).

## 5. Setup order

1. Paddle **sandbox** account (no review, nothing public): create products and prices, test checkout
   and license webhooks against the Nemukaba app.
2. After AWS Marketplace listing is done: Paddle **live** account as KoolHippo LLC (EIN, Madison AL
   address), payout to DCU business checking (owner types bank details).
3. Publish sections 1-4 on koolhippo.com, then submit koolhippo.com for Paddle domain review.
