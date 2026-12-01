# FOODíE v10 release notes

## Included
- Existing v9 ordering, multi-stall checkout, demo payment, policy consent, staff queue, notifications and account flows retained.
- SQLite migrations for product image metadata, featured/archive flags, product review records, inventory/report indexes, and historical product/stall name snapshots on order lines.
- Admin quick navigation, sales report page and CSV export with date filters and spreadsheet-formula injection protection.
- Inventory movement history and reason-based restock forms for administrators.
- Verified-purchase product reviews restricted to completed customer orders, with admin visibility moderation.
- Existing customer order history remains at My Orders; order lines now retain product/stall name snapshots for historical display after product edits.

## Important hosting limitation
This release intentionally keeps SQLite and local file storage as requested. Render's ephemeral filesystem can reset the SQLite database and uploaded files on redeploy, restart, or instance replacement. Use this hosted configuration for demonstrations only unless a persistent disk and backup plan are configured. Demo GCash/Maya flows do not move real money.

## Run locally
1. Install Python 3.10+ and dependencies: `pip install -r requirements.txt`.
2. Run `python app.py`.
3. Open `http://127.0.0.1:5000`.
4. Existing database files are migrated by the app on startup; keep a backup before replacing your current project.
