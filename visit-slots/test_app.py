import unittest
import app

class Cases(unittest.TestCase):
    def test_nested(self):
        self.assertEqual(list(app.windows([(500, 700), (600, 650), (730, 1100)])), [(700, 730)])

    def test_boundary(self):
        self.assertEqual(list(app.windows([(570, 1020)])), [(540, 570)])
        self.assertEqual(list(app.windows([(0, 1440)])), [])
        with self.assertRaises(ValueError):
            list(app.windows([(10, 9)]))
