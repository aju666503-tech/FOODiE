import unittest
from pathlib import Path
import multi_stall

ROOT = Path(__file__).resolve().parents[1]

class StallLogoTests(unittest.TestCase):
    def test_every_seeded_stall_has_an_existing_logo(self):
        for name, _slug in multi_stall.STALLS:
            self.assertIn(name, multi_stall.STALL_LOGO_FILES)
            logo = ROOT / 'frontend' / 'static' / 'images' / 'stalls' / multi_stall.STALL_LOGO_FILES[name]
            self.assertTrue(logo.is_file(), f'Missing logo for {name}: {logo}')

    def test_logo_templates_use_explicit_logo_file(self):
        home = (ROOT / 'frontend' / 'templates' / 'home.html').read_text(encoding='utf-8')
        store = (ROOT / 'frontend' / 'templates' / 'store.html').read_text(encoding='utf-8')
        self.assertIn('st.logo_file', home)
        self.assertIn('stall.logo_file', store)
        self.assertNotIn("st.slug ~ '.svg'", home)
        self.assertNotIn("stall.slug ~ '.svg'", store)

if __name__ == '__main__':
    unittest.main()
