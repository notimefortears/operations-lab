import unittest
import app

class Cases(unittest.TestCase):
    def test_conflict(self):
        rows = [dict(tenant="A", account=a, rent="1") for a in ["X", " X"]]
        self.assertEqual(sum("review" in x for x in app.audit(rows)), 2)

    def test_money(self):
        def check(value):
            return next(app.audit([dict(tenant="A", account="X", rent=value)]))
        self.assertEqual(check("2,01")["cents"], 201)
        for value in ("0", "NaN", "1.003"):
            self.assertIn("review", check(value))
