"""FOODíE v10 migration and business-rule regression tests."""
import shutil
import tempfile
import unittest
from pathlib import Path
import model

ROOT = Path(__file__).resolve().parents[1]

class FoodieV10Tests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / 'v10.db'
        shutil.copy2(ROOT / 'database' / 'canteen.db', self.path)
        self.previous = model.DB_NAME
        model.DB_NAME = str(self.path)
        model.init_db()

    def tearDown(self):
        model.DB_NAME = self.previous
        self.temp.cleanup()

    def test_v10_tables_and_snapshot_columns_exist(self):
        c=model.db()
        try:
            cols={r['name'] for r in c.execute('PRAGMA table_info(order_items)')}
            self.assertIn('product_name_snapshot', cols)
            self.assertIn('stall_name_snapshot', cols)
            self.assertTrue(c.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='product_reviews'").fetchone())
        finally: c.close()

    def test_restock_records_actor_reason_and_balance(self):
        uid,_=model.register('Restock Admin','restock-admin@example.test','StrongPass123',privacy_accepted=True,terms_accepted=True)
        item=model.get_item(1); before=item['stock']
        self.assertTrue(model.update_stock(1,4,uid,'Weekly supplier delivery'))
        c=model.db()
        try:
            movement=c.execute('SELECT * FROM inventory_movements WHERE menu_item_id=1 ORDER BY id DESC LIMIT 1').fetchone()
            self.assertEqual(movement['movement_type'],'Restock')
            self.assertEqual(movement['stock_before'],before)
            self.assertEqual(movement['stock_after'],before+4)
            self.assertEqual(movement['actor_id'],uid)
            self.assertEqual(movement['note'],'Weekly supplier delivery')
        finally: c.close()

    def test_order_lines_keep_product_name_snapshot(self):
        uid,_=model.register('Snapshot Customer','snapshot-customer@example.test','StrongPass123',privacy_accepted=True,terms_accepted=True)
        oid=model.create_order(uid,{1:1},'Pay Later','Pickup')
        order=model.order(oid,uid)
        self.assertEqual(order['items'][0]['name'],model.get_item(1)['name'])
        self.assertTrue(order['items'][0]['product_name_snapshot'])


    def test_low_stock_transition_notifies_admin_and_assigned_staff(self):
        admin_id,_=model.register('Stock Admin','stock-admin@example.test','StrongPass123',privacy_accepted=True,terms_accepted=True)
        c=model.db(); c.execute("UPDATE users SET role='admin' WHERE id=?",(admin_id,)); c.commit(); c.close()
        stall_id=model.get_item(1)['stall_id']
        ok,error=model.add_staff('Stock Staff','stock-staff@example.test','StrongPass123',stall_id=stall_id)
        self.assertTrue(ok,error)
        c=model.db()
        try:
            staff_id=c.execute("SELECT id FROM users WHERE email='stock-staff@example.test'").fetchone()['id']
            stock=model.get_item(1)['stock']
            c.execute('UPDATE menu_items SET low_stock_threshold=? WHERE id=1',(stock-1,)); c.commit()
        finally: c.close()
        model.update_stock(1,-2,admin_id,'Test stock reduction')
        self.assertTrue(any(n['title']=='Low stock alert' for n in model.notifications(admin_id)))
        self.assertTrue(any(n['title']=='Low stock alert' for n in model.notifications(staff_id)))

    def test_reviews_reject_duplicate_purchase_review_at_database_level(self):
        c=model.db()
        try:
            indexes={r['name'] for r in c.execute("PRAGMA index_list('product_reviews')")}
            self.assertTrue(any('order_item_id' in name or name.startswith('sqlite_autoindex_product_reviews') for name in indexes))
        finally: c.close()

if __name__=='__main__': unittest.main()
