## Liquor Marketplace Backend (Django + PostgreSQL)

### Quickstart

1. Create and activate venv (Windows PowerShell):
```powershell
python -m venv .venv
& ".venv/Scripts/Activate.ps1"
```

2. Install dependencies:
```powershell
pip install -r requirements.txt
```

3. Create `.env` file:
```env
DEBUG=True
SECRET_KEY=dev-secret-change-me
DATABASE_URL=postgres://postgres:postgres@localhost:5432/liquor_marketplace
ALLOWED_HOSTS=127.0.0.1,localhost
TIME_ZONE=UTC
```

4. Create project DB and run migrations:
```powershell
python manage.py migrate
python manage.py createsuperuser
```

5. Run server:
```powershell
python manage.py runserver
```

### Apps and Responsibilities
- `accounts`:
  - Models: `User` (types: Buyer, Seller, DeliveryPartner), `BuyerProfile`, `SellerProfile`, `DeliveryPartnerProfile`
  - Purpose: Authentication, authorization, and role-specific profile data
  - Debug: Admin lists by role; ensure `AUTH_USER_MODEL=accounts.User`
- `catalog`:
  - Models: `ProductCategory`, `Product`
  - Purpose: Sellers list products within categories; Buyers browse products
  - Debug: Check product active flag and seller ownership
- `orders`:
  - Models: `Order`, `OrderItem`
  - Purpose: Buyers place orders, items reference products and snapshot price
  - Debug: Status transitions: pending → confirmed → delivered / cancelled
- `payments`:
  - Models: `ContactFeeTransaction`, `DeliverySubscription`
  - Purpose: Contact fee payment before placing order; optional delivery subscription
  - Debug: Link `ContactFeeTransaction` to `Order` if applicable
- `delivery`:
  - Models: `DeliveryAssignment`
  - Purpose: Assign delivery partner, track pickup and delivery status
  - Debug: One-to-one with `Order`, status flow and timestamps

### Debugging Aids
- `django-extensions` enabled
- Structured logging configured in `settings.py`
- Admin registered for all core models

### Seed Data
Run:
```powershell
python manage.py loaddata seed.json
```
See `fixtures/seed.json`.

## Process Flow (Backend Responsibilities)
- Registration and Profiles:
  - Create `User` with `user_type` then the corresponding profile model.
- Browsing and Listing:
  - Sellers create `Product` under a `ProductCategory`.
  - Buyers list and filter `Product`s (e.g., by category).
- Cart and Order Placement:
  - Buyers add items client-side; server creates `Order` and `OrderItem`s from request payload.
  - Before order placement, create `ContactFeeTransaction` and mark `succeeded=True` when paid.
- Order Lifecycle:
  - `Order.status` transitions: `pending` → `confirmed` → `delivered` or `cancelled`.
- Delivery Subscription (optional):
  - Buyers can create/renew `DeliverySubscription` for discounted deliveries.
- Delivery Assignment:
  - Create `DeliveryAssignment` linked to the `Order` and a `DeliveryPartnerProfile`.
  - Status transitions: `assigned` → `picked_up` → `delivered` or `cancelled`.

## Backend APIs and Auth (per Spec)
- Auth: use DRF + SimpleJWT for token-based auth (access/refresh). Add endpoints: `/api/auth/register/`, `/api/auth/login/`, `/api/auth/token/refresh/`.
- Products: list/search with filters `/api/products/` and detail `/api/products/{id}/` (telegram not exposed here).
- Payments: contact fee intent `/api/payments/contact/`, Stripe webhook `/api/webhooks/stripe/`, reveal contact `/api/contact/reveal/{token}/`.
- Subscriptions: delivery owner subscribe `/api/subscriptions/subscribe/`.
- Admin: site config `/api/admin/siteconfig/` to drive editable frontend.

Notes:
- Webhook must verify Stripe signature; on success, create `ContactFeeTransaction`, generate `contact_token` with expiry and mark `status=succeeded`.
- Store minimal PII, use HTTPS and secure secrets via env vars.

## Task Breakdown (What each app does)
- Accounts: user auth, role enforcement, profile CRUD
- Catalog: category & product CRUD, product visibility
- Orders: order creation, item snapshot pricing, totals
- Payments: contact fee recording, subscription state
- Delivery: assignment management, delivery status updates



