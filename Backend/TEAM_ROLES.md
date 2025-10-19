## Backend Team Roles and Responsibilities

### Jonathan — Accounts & Authentication Lead
- Owns `accounts` app: `User`, `BuyerProfile`, `SellerProfile`, `DeliveryPartnerProfile`
- Ensures `AUTH_USER_MODEL` integrity, admin usability, and profile creation flows
- Adds permission classes and role-based access checks (e.g., seller-only product create)

### immy — Catalog & Product Domain
- Owns `catalog` app: `ProductCategory`, `Product`
- Implements product CRUD, search and filtering, category management
- Validates seller ownership and product active status

### Paul — Orders & Checkout
- Owns `orders` app: `Order`, `OrderItem`
- Implements order creation from cart payload, snapshot pricing, totals
- Manages order status transitions and basic notifications hooks

### Rachel — Payments & Subscriptions
- Owns `payments` app: `ContactFeeTransaction`, `DeliverySubscription`
- Integrates contact fee payment flow; links transactions to orders
- Manages subscription lifecycle and renewal

### Derrick — Delivery & Assignment Workflow
- Owns `delivery` app: `DeliveryAssignment`
- Implements assignment creation, status updates (assigned → picked_up → delivered)
- Coordinates with Orders for delivery completion updates

### Shared Standards
- Add admin registrations and search filters for all models
- Provide DRF serializers and viewsets with clear permissions
- Write minimal fixtures in `fixtures/seed.json` for local testing
- Use structured logging and consistent status transitions


