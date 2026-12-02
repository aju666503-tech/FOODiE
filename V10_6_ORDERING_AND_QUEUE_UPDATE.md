# FOODíE v10.6 – Flexible Ordering, Queue Awareness and Checkout Policy

- Customers can choose ASAP ordering or optional scheduled pickup (15-minute increments, 8 AM–7 PM Philippine time, up to 7 days ahead).
- Pickup times are no longer blocked by configured per-slot order caps. Queue workload is advisory, not a customer-facing reservation limit. Busy warnings report the busiest participating stall queue.
- Regular service fee: ₱7 per checkout. Priority service fee: ₱15 per checkout. Priority receives scheduling consideration but is not an exact-time guarantee.
- Checkout requires explicit acceptance of the order/cancellation policy. Acceptance time and policy version are stored with the order.
- Order records store order type, service fee, and estimated ready time. Staff queue cards identify priority orders.

The current estimate is a heuristic based on item preparation time and active stall queue count. It is an estimate, not a guaranteed service-level commitment. Actual operational performance should be validated with real canteen data before treating it as a guaranteed pickup promise.

Hosting note: SQLite and local uploads are retained as requested. Render's local filesystem may be ephemeral; use persistent storage/backups before relying on it for production data.
