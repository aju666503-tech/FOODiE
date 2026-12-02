# FOODiE clean-account setup and live reset

This package ships **without a SQLite database or pre-created user accounts**. The application retains the one-time `/setup` page for creating the first administrator, customer self-registration at `/register`, and administrator-managed staff creation. `/setup` is available only while no administrator exists.

## Important: source deployment does not erase Render data

Render's Persistent Disk stores `database/canteen.db` separately from the Git repository. Deploying this source package will not remove accounts or orders already stored on that disk.

## Before a live reset

1. Log in to FOODiE as the current administrator.
2. Download a database backup using the application's admin backup function and copy it off the Render host. Verify that the downloaded file is present and keep a second copy.
3. Confirm that the Render service has its Persistent Disk attached and note the configured mount path. The app's default database path is `<app directory>/database/canteen.db`; if Render uses a different configured database path, adjust the script's `DB` path before running it.
4. Deploy this source package to the existing GitHub repository while preserving `.git`, `.env`, `.venv`, and local database/backups. Do not commit database or backup files.
5. In Render, open the service Shell (if available) and change directory to the deployed application directory containing `app.py` and this script.
6. Run the reset only after confirming the backup and target database path:

   ```bash
   python reset_live_accounts_orders.py --confirm-reset FOODIE-RESET-ALL-ACCOUNTS-AND-ORDERS
   ```

The script creates and integrity-checks an additional SQLite backup under `backups/` before it changes data. It then removes user accounts, orders, order items, refunds, reviews, notifications, policy acceptances, staff assignments, and order-linked stall records. It preserves stalls, menu items, prices, stock, inventory movement history, logs (user IDs are cleared), and stall capacity settings. The reset is transactional and checks foreign-key integrity before commit.

**Do not run this script against the wrong database. Do not delete the Render Persistent Disk.** If Render Shell is unavailable, do not improvise by deleting the database file; use a controlled maintenance procedure with the exact persistent-disk path.

## After reset

1. Restart/redeploy the Render service if required.
2. Open `https://YOUR-FOODIE-DOMAIN/setup` and create the first administrator with a strong password.
3. Confirm administrator login.
4. Create staff accounts and assign each staff member to the correct stall.
5. Test customer registration and a small test order.
6. Keep the pre-reset backup off-host until the new deployment is verified.

## What this does not do

- It does not automatically reset the live database during deployment.
- It does not remove stalls, products, prices, or current stock.
- It does not guarantee that every third-party integration or external payment record is erased. The app's demo payment gateway is simulated; check any external systems separately if configured.
