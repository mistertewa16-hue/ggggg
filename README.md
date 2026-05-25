# CartRevive AI — Shopify Revenue Recovery SaaS

CartRevive AI is a focused Shopify SaaS app that helps stores recover abandoned checkouts and increase average order value through AI-generated multi-step recovery flows (email + SMS + discount ladder).

## SaaS Positioning

- **Target users:** Shopify stores doing $20k–$2M annual GMV
- **Pain point:** abandoned checkout recovery is generic, manual, and poorly segmented
- **Core outcome:** recover more carts with personalized, time-based, product-aware messages
- **Price range:** **$29–$299/month**

## Pricing

- **Starter — $29/mo**: up to 500 recovered checkouts tracked, 1,000 outbound messages
- **Growth — $99/mo**: up to 3,000 recovered checkouts, 10,000 outbound messages, advanced segments
- **Scale — $299/mo**: up to 15,000 recovered checkouts, 50,000 outbound messages, priority support/API

## MVP Features (Built in this repo)

1. **Marketing site + waitlist capture**
2. **Simple admin dashboard skeleton** with key KPIs and plan cards
3. **Subscription tiers endpoint** (`/api/plans`) to support billing UI wiring
4. **Architecture for Shopify + billing integration** documented for implementation

## Local Run

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open: `http://127.0.0.1:8000`

## Next Build Steps (Production)

1. Add Shopify OAuth + embedded app auth
2. Add abandoned checkout webhook ingestion
3. Add job queue for multi-step recovery cadences
4. Add Stripe billing and usage metering
5. Add email/SMS providers (Postmark + Twilio)
6. Add analytics attribution (recovered revenue, campaign lift)
