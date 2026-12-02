# FOODíE v10.4 — Canteen Flow Improvements

## Included
- Added a separate `/menu` page for the complete available product catalog, with search, stall, and category filters.
- Updated the sidebar Menu link to open the new catalog page. Home remains the campus stall discovery page and now links directly to the full menu.
- Added scheduled pickup selection during checkout. Available slots are generated from the next seven days and omit slots outside the ordering window or at capacity.
- Added per-stall capacity settings. Assigned staff can set the maximum orders per 15-, 30-, or 60-minute slot (1–100 orders).
- Enforced slot capacity inside the SQLite order-creation transaction, per stall, so multi-stall orders must have capacity at every participating stall.
- Added a kitchen queue grouped into Received, Preparing, and Ready stages, sorted by scheduled pickup time.
- Added scheduled pickup information to staff order records, customer order history, and order tracking.
- Added responsive styling for the menu filters, capacity controls, and kitchen queue.

## Data migration
The application adds `orders.scheduled_pickup_at` and creates `stall_capacity_settings` automatically through the existing idempotent database initialization. Existing orders are retained and display as having no scheduled pickup time. Existing stalls default to 5 orders per 15-minute slot until staff changes the setting.

## Operational notes
- Staff capacity settings apply only to their assigned stalls.
- A multi-stall checkout is accepted only when every stall in the cart has capacity for the selected pickup slot.
- Existing checkout callers that do not supply a scheduled time are assigned to the next configured slot automatically.
- Demo payment methods and the existing multi-stall checkout / fulfillment model are unchanged.
- The application still uses SQLite and local image storage. A persistent volume and backups are required for durable hosted deployment.

## Verification
- Python compilation passed.
- All Jinja templates parsed successfully.
- Automated test suite: 32 passed.
- Added a regression test confirming that a full pickup slot rejects an additional order.
- Flask runtime rendering was not executed in this build environment because Flask is not installed here; install `requirements.txt` and run locally for browser-level verification.
