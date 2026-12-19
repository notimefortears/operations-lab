import unittest
import app

class Cases(unittest.TestCase):
    def setUp(self):
        self.db = app.sqlite3.connect(":memory:")
        self.row = dict(id="x", day="2026-01-01", units="3")
        app.ingest(self.db, [self.row])

    def test_replay(self):
        self.assertEqual(app.ingest(self.db, [self.row])[0][1], 3)

    def test_atomicity(self):
        with self.assertRaises(ValueError):
            app.ingest(self.db, [dict(self.row, id="y"), dict(self.row, units="4")])
        self.assertEqual(app.ingest(self.db, [])[0][1], 3)
