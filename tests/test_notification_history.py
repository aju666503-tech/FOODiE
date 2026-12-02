"""Regression tests for independent, persistent per-stall staff notifications."""
import shutil
import tempfile
import unittest
from pathlib import Path
import model

ROOT = Path(__file__).resolve().parents[1]

class StaffNotificationHistoryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / 'notifications.db'
        shutil.copy2(ROOT / 'database' / 'canteen.db', self.path)
        self.previous = model.DB_NAME
        model.DB_NAME = str(self.path)
        model.init_db()

    def tearDown(self):
        model.DB_NAME = self.previous
        self.temp.cleanup()

    def test_multi_stall_notifications_have_independent_read_status_and_stay_in_history(self):
        customer_id, _ = model.register('History Customer', 'history-customer@example.test', 'StrongPass123', privacy_accepted=True, terms_accepted=True)
        c = model.db()
        try:
            products = c.execute('''SELECT id,stall_id FROM menu_items WHERE available=1 AND stock>0 AND stall_id IS NOT NULL GROUP BY stall_id ORDER BY stall_id LIMIT 2''').fetchall()
            self.assertEqual(len(products), 2)
            staff_stall_ids = [row['stall_id'] for row in products]
        finally:
            c.close()
        ok, error = model.add_staff('Multi Stall Staff', 'multi-stall-history@example.test', 'StrongPass123', stall_id=staff_stall_ids[0])
        self.assertTrue(ok, error)
        c = model.db()
        try:
            staff_id = c.execute("SELECT id FROM users WHERE email='multi-stall-history@example.test'").fetchone()['id']
        finally:
            c.close()
        import multi_stall
        c = model.db()
        try:
            self.assertTrue(multi_stall.assign_staff(c, staff_id, staff_stall_ids[1]))
        finally:
            c.close()
        cart = {int(row['id']): 1 for row in products}
        order_id = model.create_order(customer_id, cart, 'Pay Later', 'Pickup')
        self.assertIsNotNone(order_id)
        notices = [n for n in model.notifications(staff_id) if n['title'] == 'New stall order']
        self.assertEqual(len(notices), 2)
        self.assertEqual({n['stall_id'] for n in notices}, set(staff_stall_ids))
        self.assertTrue(model.mark_notification_read(staff_id, notices[0]['id']))
        refreshed = {n['id']: n for n in model.notifications(staff_id)}
        self.assertIsNotNone(refreshed[notices[0]['id']]['read_at'])
        self.assertIsNone(refreshed[notices[1]['id']]['read_at'])
        self.assertEqual(sum(1 for n in refreshed.values() if n['title'] == 'New stall order'), 2)

if __name__ == '__main__':
    unittest.main()
