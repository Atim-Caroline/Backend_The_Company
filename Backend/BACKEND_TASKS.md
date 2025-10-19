## Backend Tasks (Role-Aligned)

### Jonathan — Accounts & Auth
- Implement JWT auth endpoints (register/login/refresh) with SimpleJWT
- Email verification flow and password reset endpoints
- Role-based permissions utilities used across apps

### immy — Catalog
- Extend product filters (search, price, abv, brand, category)
- Serializer/ViewSet for `Product` and `ProductCategory`
- Ensure telegram_username is never exposed in product serializers

### Paul — Orders
- Endpoints to create orders from cart payload; snapshot pricing
- Ensure contact fee transaction link is optional but validated when present
- Order status transitions and signals for notifications

### Rachel — Payments
- Stripe integration: contact fee PaymentIntent endpoint and webhook
- Generate secure one-time `contact_token` with expiry on success
- Reveal endpoint consuming token; refunds handling and status updates

### Derrick — Delivery & Subscriptions
- Delivery subscription endpoints (Stripe Subscriptions) and webhook handling
- Delivery assignment endpoints and status updates (assigned → picked_up → delivered)
- Admin site config endpoints and audit log entries

### Cross-Cutting
- Add django-filter, ordering, search to list endpoints
- Structured logging and error handling for webhooks and critical flows
- Seed fixtures for demo environment

## Inter-Role Dependencies (Who relies on whom and why)

- Jonathan ➜ immy, Paul, Rachel, Derrick
  - Auth and roles underpin all protected endpoints. Others depend on JWT auth, role checks, and profile availability.
- immy ➜ Jonathan, Paul
  - Requires seller auth/permissions from Jonathan. Paul depends on stable Product models/serializers for order creation.
- Paul ➜ Jonathan, immy, Rachel, Derrick
  - Needs authenticated buyers/sellers (Jonathan), product data/pricing (immy), contact fee status (Rachel), and delivery assignment hooks (Derrick).
- Rachel ➜ Jonathan, Paul
  - Uses authenticated users (Jonathan); updates Order/contact flows (Paul) via webhooks and transaction status.
- Derrick ➜ Jonathan, Paul, Rachel
  - Assignments require authenticated delivery partners (Jonathan), confirmed orders (Paul), and active subscriptions (Rachel).

## Handoffs & Interfaces

- Accounts → Catalog: seller profile id for product ownership validation.
- Catalog → Orders: product IDs and snapshot pricing for order creation.
- Payments → Orders: contact_fee_transaction id and token issuance on webhook success.
- Subscriptions (Payments) → Delivery: active subscription check before accepting assignments.
- Orders → Delivery: one-to-one `DeliveryAssignment` creation after order confirmation.


