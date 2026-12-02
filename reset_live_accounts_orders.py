"""One-time, explicitly confirmed reset for a FOODiE SQLite deployment.

Preserves stalls, menu items, prices, stock, and stall capacity settings.
Removes all users, orders, order lines, order-linked records, reviews,
notifications, policy acceptances, and staff assignments. Historical logs and
inventory movements are retained with actor references anonymized (NULL).

Run ONLY from the deployed app directory after taking an off-host backup:
  python reset_live_accounts_orders.py --confirm-reset FOODIE-RESET-ALL-ACCOUNTS-AND-ORDERS
"""
from __future__ import annotations
import argparse
import shutil
import sqlite3
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DB = ROOT / "database" / "canteen.db"
CONFIRM = "FOODIE-RESET-ALL-ACCOUNTS-AND-ORDERS"

# Explicit allow-list: no catalog, stall, or inventory tables are deleted.
DELETE_TABLES = (
    "product_reviews",
    "refund_requests",
    "order_view_hides",
    "user_notifications",
    "policy_acceptances",
    "stall_orders",
    "stall_earnings",
    "order_items",
    "orders",
    "staff_stalls",
    "users",
)


def main() -> int:
    parser = argparse.ArgumentParser(description="Reset FOODiE accounts and order history.")
    parser.add_argument("--confirm-reset", required=True, help="Must exactly match the destructive confirmation phrase.")
    args = parser.parse_args()
    if args.confirm_reset != CONFIRM:
        parser.error("Confirmation phrase did not match; no changes were made.")
    if not DB.is_file():
        raise SystemExit(f"Database not found: {DB}. No changes were made.")

    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    backup_dir = ROOT / "backups"
    backup_dir.mkdir(parents=True, exist_ok=True)
    backup_path = backup_dir / f"canteen-pre-reset-{stamp}.db"

    # SQLite's backup API produces a consistent backup even if WAL is active.
    source = sqlite3.connect(str(DB), timeout=30)
    try:
        backup = sqlite3.connect(str(backup_path))
        try:
            source.backup(backup)
        finally:
            backup.close()
        check = sqlite3.connect(str(backup_path))
        try:
            result = check.execute("PRAGMA integrity_check").fetchone()[0]
            if result != "ok":
                raise RuntimeError(f"Backup integrity check failed: {result}. Reset aborted.")
        finally:
            check.close()

        existing = {r[0] for r in source.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        required = {"users", "orders", "order_items", "menu_items", "stalls"}
        missing = required - existing
        if missing:
            raise RuntimeError(f"Unexpected database schema; missing tables: {', '.join(sorted(missing))}. Reset aborted.")

        source.execute("PRAGMA foreign_keys=OFF")
        source.execute("BEGIN IMMEDIATE")
        # Keep audit/inventory history, but remove links to deleted identities.
        if "logs" in existing:
            source.execute("UPDATE logs SET user_id=NULL")
        if "inventory_movements" in existing:
            source.execute("UPDATE inventory_movements SET actor_id=NULL")
        if "stall_capacity_settings" in existing:
            source.execute("UPDATE stall_capacity_settings SET updated_by=NULL")

        for table in DELETE_TABLES:
            if table in existing:
                source.execute(f'DELETE FROM "{table}"')

        violations = source.execute("PRAGMA foreign_key_check").fetchall()
        if violations:
            source.rollback()
            raise RuntimeError(f"Foreign-key validation failed ({len(violations)} issue(s)); reset rolled back.")
        source.commit()
        print("FOODiE reset completed.")
        print(f"Verified pre-reset backup: {backup_path}")
        print("Deleted account/order data: users, orders, order items, refunds, reviews, notifications, policy acceptances, staff assignments, and order-linked stall records.")
        print("Preserved: stalls, menu items, prices, stock, inventory movement history, logs (actor IDs cleared), and stall capacity settings.")
        print("Next: visit /setup to create the first administrator. The setup page closes after the first admin is created.")
    finally:
        source.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
