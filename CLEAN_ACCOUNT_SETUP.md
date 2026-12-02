# FOODíE — Clean Account Setup

This project package is prepared without any pre-existing user accounts.

## Account state

- No customer accounts are included.
- No staff accounts are included.
- No administrator accounts are included.
- No SQLite database file is bundled. The application creates/updates its schema on startup using its normal database initialization.
- The first administrator must be created through the one-time `/setup` page. The setup page becomes unavailable after an administrator exists.
- Customers create their own accounts through the registration page.
- Staff accounts are created by an administrator and assigned to stalls through the admin workspace.

## Important distinction

The application may initialize its built-in stall and product catalog when the database is empty. This is application catalog setup, not pre-created customer, staff, or administrator accounts. No customer/order history or user accounts are preloaded in this package.

## Starting with a fresh local database

1. Stop the FOODíE application.
2. Back up any existing `database/canteen.db` before changing anything.
3. For a genuinely fresh installation, make sure `database/canteen.db` does not exist before first launch. This removes all local database records, so do this only if you intentionally want a fresh database.
4. Start the app using `run_foodie.bat` or your normal Flask command.
5. Open the app and complete the one-time administrator setup at `/setup`.
6. Use the admin workspace to create staff accounts and assign stalls. Customers can register through the customer registration page.

If you are updating an existing installation and want to preserve its data, do not delete or replace `database/canteen.db`. The clean-account guarantee applies to the supplied project package, not to an existing database already on your computer or Render persistent storage.
