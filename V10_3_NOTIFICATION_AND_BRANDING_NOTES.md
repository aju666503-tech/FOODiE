# FOODíE v10.3 — Staff Notification History and Official Branding

## Changes
- Added the supplied FOODíE logo to the sidebar brand area, sign-in/account pages, and footer.
- Added the logo asset at `frontend/static/images/branding/foodie-logo.webp`.
- Staff order notifications are stored separately for each assigned staff account and stall.
- Added `stall_id` and `order_id` metadata to notifications using a backward-compatible SQLite migration.
- Staff dashboard now displays notification history, including read notifications, with All / Unread / Read filters.
- Opening a staff notification marks only that notification as read and then opens its destination.
- Read notifications remain visible; the unread count decreases independently.
- Polling refreshes the full recent history and does not replace it with an unread-only list.
- Existing customer ordering, checkout, inventory, and demo payment flows were left unchanged.

## Verification
- Python compilation passed for `app.py`, `model.py`, `multi_stall.py`, and `payment_gateway.py`.
- All 31 automated unit tests passed, including a new multi-stall notification isolation/read-history regression test.
- Flask/Jinja runtime rendering could not be executed in the build environment because Flask is not installed there. Install dependencies from `requirements.txt` before running the app locally.

## Update existing GitHub project
1. Extract this ZIP over the existing project folder, replacing project files.
2. Keep your existing `.git` folder, `database/canteen.db`, and any uploaded product images.
3. Run:
   ```powershell
   git status
   git add .
   git commit -m "FOODiE v10.3 notification history and branding"
   git push origin main
   ```
4. Wait for the Render deployment to show **Live**, then hard-refresh the browser with `Ctrl + F5`.

The deployment continues to use SQLite and local image storage as previously selected. On Render Free, local files/database may not be durable across service restarts or redeployments; keep backups and treat this as a demo deployment.
